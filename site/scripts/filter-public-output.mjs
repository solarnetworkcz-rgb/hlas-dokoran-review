import { lstat, readFile, readdir, realpath, unlink } from "node:fs/promises";
import { basename, dirname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const MASTER_NAME = "archive-content.json";
const RECORD_COUNT = 63;

function fail(code) {
  throw new Error(code);
}

async function requireRegularFile(path, code) {
  const info = await lstat(path).catch(() => null);
  if (!info || !info.isFile() || info.isSymbolicLink()) fail(code);
}

async function requireDirectory(path, code) {
  const info = await lstat(path).catch(() => null);
  if (!info || !info.isDirectory() || info.isSymbolicLink()) fail(code);
}

async function deriveTrustedDistRoot() {
  if (process.argv.length !== 2) fail("unexpected-arguments");
  const modulePath = fileURLToPath(import.meta.url);
  const scriptPath = await realpath(modulePath).catch(() => null);
  if (!scriptPath || basename(scriptPath) !== "filter-public-output.mjs" || basename(dirname(scriptPath)) !== "scripts") {
    fail("script-location-invalid");
  }
  const siteRoot = resolve(dirname(scriptPath), "..");
  const canonicalSiteRoot = await realpath(siteRoot).catch(() => null);
  if (canonicalSiteRoot !== siteRoot) fail("site-root-not-canonical");
  const canonicalCwd = await realpath(process.cwd()).catch(() => null);
  if (canonicalCwd !== siteRoot) fail("cwd-does-not-match-site-root");

  const packagePath = join(siteRoot, "package.json");
  await requireRegularFile(packagePath, "package-manifest-missing-or-invalid");
  let packageJson;
  try {
    packageJson = JSON.parse(await readFile(packagePath, "utf8"));
  } catch {
    fail("package-manifest-invalid");
  }
  if (packageJson.name !== "hlas-dokoran-site") fail("package-manifest-identity-invalid");

  const distRoot = resolve(siteRoot, "dist");
  if (relative(siteRoot, distRoot) !== "dist") fail("output-boundary-invalid");
  const canonicalDistRoot = await realpath(distRoot).catch(() => null);
  if (canonicalDistRoot !== distRoot) fail("output-path-not-canonical");
  await requireDirectory(distRoot, "public-output-directory-missing-or-invalid");
  return { siteRoot, distRoot };
}

async function requireRetainedArchivePaths(distRoot) {
  await requireRegularFile(join(distRoot, "archive-index.json"), "archive-index-missing-or-invalid");
  const recordDirectory = join(distRoot, "archive-records");
  await requireDirectory(recordDirectory, "archive-records-directory-missing-or-invalid");
  const actual = await readdir(recordDirectory);
  const expected = new Set(Array.from({ length: RECORD_COUNT }, (_, index) => String(index) + ".json"));
  if (actual.length !== expected.size || actual.some((name) => !expected.has(name))) {
    fail("archive-record-list-invalid");
  }
  for (const name of expected) {
    await requireRegularFile(join(recordDirectory, name), "archive-record-file-missing-or-invalid");
  }
}

async function findMasterFiles(directory, found) {
  const entries = await readdir(directory, { withFileTypes: true });
  for (const entry of entries) {
    const target = join(directory, entry.name);
    if (entry.isSymbolicLink()) fail("public-output-symlink-unreviewed");
    if (entry.isDirectory()) {
      await findMasterFiles(target, found);
      continue;
    }
    if (!entry.isFile()) fail("public-output-entry-type-unreviewed");
    if (entry.name === MASTER_NAME) found.push(resolve(target));
  }
}

async function main() {
  const { siteRoot, distRoot } = await deriveTrustedDistRoot();
  await requireRetainedArchivePaths(distRoot);
  const expectedMaster = resolve(join(distRoot, MASTER_NAME));
  const found = [];
  await findMasterFiles(distRoot, found);
  if (found.length !== 1 || found[0] !== expectedMaster) fail("archive-content-output-ambiguous");
  await requireRegularFile(expectedMaster, "archive-content-output-missing-or-invalid");

  await unlink(expectedMaster);
  const canonicalDistAfter = await realpath(distRoot).catch(() => null);
  if (canonicalDistAfter !== distRoot) fail("output-root-changed-during-filter");
  const remaining = [];
  await findMasterFiles(distRoot, remaining);
  if (remaining.length !== 0) fail("archive-content-output-remains");
  await requireRetainedArchivePaths(distRoot);
  if (resolve(distRoot) !== resolve(siteRoot, "dist")) fail("output-boundary-changed");
  console.log("public build filter: excluded one master; retained 63 record paths");
}

await main();
