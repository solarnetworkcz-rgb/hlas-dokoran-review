import { lstat, readFile, readdir, realpath, unlink } from "node:fs/promises";
import { basename, dirname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const MASTER_NAME = "archive-content.json";
const TOPICS_NAME = "archive-topics.json";
const REDACTED = new Set([10,14,24,32]);
const PLACEHOLDER_TITLE = "Historický obsah skryt do schválení";
const PLACEHOLDER_HTML = "<p>Historický obsah není v tomto náhledu k dispozici.</p>";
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

async function requireRedactedArchive(distRoot) {
  let index;
  try { index = JSON.parse(await readFile(join(distRoot,"archive-index.json"),"utf8")); }
  catch { fail("archive-public-index-invalid"); }
  if (index.schemaVersion !== 1 || index.recordCount !== RECORD_COUNT || !Array.isArray(index.records) || index.records.length !== RECORD_COUNT) fail("archive-public-index-invalid");
  for (const id of REDACTED) {
    const row = index.records[id], url = "urn:hlas-dokoran:redacted:" + id;
    if (!row || row.id !== id || row.title !== PLACEHOLDER_TITLE || row.url !== url || row.redacted !== true || !Array.isArray(row.topicIds) || !row.topicIds.every(t => typeof t === "string") || Object.keys(row).sort().join(",") !== "id,redacted,title,topicIds,url") fail("archive-placeholder-index-mismatch");
    let detail;
    try { detail = JSON.parse(await readFile(join(distRoot,"archive-records",id+".json"),"utf8")); }
    catch { fail("archive-placeholder-record-invalid"); }
    const record = detail.record;
    if (detail.schemaVersion !== 1 || detail.id !== id || Object.keys(detail).sort().join(",") !== "id,record,schemaVersion" ||
        !record || record.title !== PLACEHOLDER_TITLE || record.url !== url || record.html !== PLACEHOLDER_HTML || record.redacted !== true ||
        Object.keys(record).sort().join(",") !== "html,redacted,title,url") fail("archive-placeholder-record-mismatch");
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
    if (entry.name === MASTER_NAME || entry.name === TOPICS_NAME) found.push(resolve(target));
  }
}

async function main() {
  const { siteRoot, distRoot } = await deriveTrustedDistRoot();
  await requireRetainedArchivePaths(distRoot);
  await requireRedactedArchive(distRoot);
  const expectedMaster = resolve(join(distRoot, MASTER_NAME));
  const expectedTopics = resolve(join(distRoot, TOPICS_NAME));
  const found = [];
  await findMasterFiles(distRoot, found);
  if (found.length !== 2 || !found.includes(expectedMaster) || !found.includes(expectedTopics)) fail("archive-content-output-ambiguous");
  await requireRegularFile(expectedMaster, "archive-content-output-missing-or-invalid");
  await requireRegularFile(expectedTopics, "archive-topics-output-missing-or-invalid");

  await unlink(expectedMaster);
  await unlink(expectedTopics);
  const canonicalDistAfter = await realpath(distRoot).catch(() => null);
  if (canonicalDistAfter !== distRoot) fail("output-root-changed-during-filter");
  const remaining = [];
  await findMasterFiles(distRoot, remaining);
  if (remaining.length !== 0) fail("archive-content-output-remains");
  await requireRetainedArchivePaths(distRoot);
  if (resolve(distRoot) !== resolve(siteRoot, "dist")) fail("output-boundary-changed");
  await requireRedactedArchive(distRoot);
  console.log("public build filter: excluded master and source topics; four placeholders, retained 63 record paths");
}

await main();
