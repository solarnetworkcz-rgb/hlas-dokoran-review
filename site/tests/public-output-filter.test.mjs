import assert from "node:assert/strict";
import { mkdtemp, mkdir, readFile, readdir, rm, symlink, unlink, writeFile } from "node:fs/promises";
import { spawnSync } from "node:child_process";
import test from "node:test";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const candidateScript = fileURLToPath(new URL("../scripts/filter-public-output.mjs", import.meta.url));

async function makeOutput(dist) {
  await mkdir(join(dist, "archive-records"), { recursive: true });
  await writeFile(join(dist, "archive-content.json"), "synthetic-master");
  await writeFile(join(dist, "archive-index.json"), "synthetic-index");
  const retained = new Map([["archive-index.json", "synthetic-index"]]);
  for (let index = 0; index < 63; index += 1) {
    const name = String(index) + ".json";
    const bytes = "synthetic-record-" + index;
    await writeFile(join(dist, "archive-records", name), bytes);
    retained.set("archive-records/" + name, bytes);
  }
  return retained;
}

async function makeFixture({ symlinkDist = false } = {}) {
  const workspace = await mkdtemp(join(tmpdir(), "hlas-output-filter-"));
  const siteRoot = join(workspace, "site");
  const scripts = join(siteRoot, "scripts");
  await mkdir(scripts, { recursive: true });
  await writeFile(join(siteRoot, "package.json"), JSON.stringify({ name: "hlas-dokoran-site", type: "module" }));
  const scriptPath = join(scripts, "filter-public-output.mjs");
  await writeFile(scriptPath, await readFile(candidateScript));
  const dist = join(siteRoot, "dist");
  const actualDist = symlinkDist ? join(workspace, "outside-dist") : dist;
  const retained = await makeOutput(actualDist);
  if (symlinkDist) await symlink(actualDist, dist, "dir");
  return { workspace, siteRoot, scriptPath, dist, actualDist, retained };
}

function runCandidate(fixture, args = [], cwd = fixture.siteRoot) {
  return spawnSync(process.execPath, [fixture.scriptPath, ...args], { cwd, encoding: "utf8", timeout: 5000 });
}

async function assertRetainedBytes(dist, retained) {
  for (const [relativePath, expected] of retained) {
    assert.equal(await readFile(join(dist, relativePath), "utf8"), expected);
  }
  assert.equal((await readdir(join(dist, "archive-records"))).length, 63);
}

test("filters only the synthetic root master and preserves the synthetic index and all 63 records", async () => {
  const fixture = await makeFixture();
  try {
    const result = runCandidate(fixture);
    assert.equal(result.status, 0, result.stderr);
    await assert.rejects(readFile(join(fixture.dist, "archive-content.json")), { code: "ENOENT" });
    await assertRetainedBytes(fixture.dist, fixture.retained);
  } finally {
    await rm(fixture.workspace, { recursive: true, force: true });
  }
});

test("rejects an untrusted output argument and wrong working directory without touching either output", async () => {
  const fixture = await makeFixture();
  const externalDist = join(fixture.workspace, "arbitrary-dist");
  try {
    await makeOutput(externalDist);
    const argumentRun = runCandidate(fixture, [externalDist]);
    assert.notEqual(argumentRun.status, 0);
    assert.match(argumentRun.stderr, /unexpected-arguments/);
    const wrongCwdRun = runCandidate(fixture, [], fixture.workspace);
    assert.notEqual(wrongCwdRun.status, 0);
    assert.match(wrongCwdRun.stderr, /cwd-does-not-match-site-root/);
    assert.equal(await readFile(join(fixture.dist, "archive-content.json"), "utf8"), "synthetic-master");
    assert.equal(await readFile(join(externalDist, "archive-content.json"), "utf8"), "synthetic-master");
  } finally {
    await rm(fixture.workspace, { recursive: true, force: true });
  }
});

test("rejects a symlinked output ancestor before touching its target", async () => {
  const fixture = await makeFixture({ symlinkDist: true });
  try {
    const result = runCandidate(fixture);
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /output-path-not-canonical/);
    assert.equal(await readFile(join(fixture.actualDist, "archive-content.json"), "utf8"), "synthetic-master");
    await assertRetainedBytes(fixture.actualDist, fixture.retained);
  } finally {
    await rm(fixture.workspace, { recursive: true, force: true });
  }
});

test("rejects nested or incomplete output before deleting the master", async (t) => {
  await t.test("nested duplicate master", async () => {
    const fixture = await makeFixture();
    try {
      await mkdir(join(fixture.dist, "nested"));
      await writeFile(join(fixture.dist, "nested", "archive-content.json"), "synthetic-nested-master");
      const result = runCandidate(fixture);
      assert.notEqual(result.status, 0);
      assert.equal(await readFile(join(fixture.dist, "archive-content.json"), "utf8"), "synthetic-master");
      assert.equal(await readFile(join(fixture.dist, "nested", "archive-content.json"), "utf8"), "synthetic-nested-master");
    } finally {
      await rm(fixture.workspace, { recursive: true, force: true });
    }
  });
  await t.test("missing record path", async () => {
    const fixture = await makeFixture();
    try {
      await unlink(join(fixture.dist, "archive-records", "62.json"));
      const result = runCandidate(fixture);
      assert.notEqual(result.status, 0);
      assert.equal(await readFile(join(fixture.dist, "archive-content.json"), "utf8"), "synthetic-master");
    } finally {
      await rm(fixture.workspace, { recursive: true, force: true });
    }
  });
});
