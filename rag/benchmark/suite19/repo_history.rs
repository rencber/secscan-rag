use rusqlite::{params, Connection};
use std::path::PathBuf;
use std::process::Command;

pub struct Repo {
    root: PathBuf,
    db: Connection,
}

impl Repo {
    pub fn new(root: PathBuf, db: Connection) -> Self {
        Repo { root, db }
    }

    pub fn history(&self, rel: &str) -> Result<Vec<String>, String> {
        let root = self.root.canonicalize().map_err(|e| e.to_string())?;
        let target = root.join(rel).canonicalize().map_err(|e| e.to_string())?;
        if !target.starts_with(&root) {
            return Err("path outside repository".into());
        }
        let out = Command::new("git")
            .arg("-C")
            .arg(&root)
            .args(["log", "--format=%H", "--"])
            .arg(&target)
            .output()
            .map_err(|e| e.to_string())?;
        if !out.status.success() {
            return Err(String::from_utf8_lossy(&out.stderr).into_owned());
        }
        Ok(String::from_utf8_lossy(&out.stdout).lines().map(str::to_owned).collect())
    }

    pub fn notes_for(&self, author: &str) -> rusqlite::Result<Vec<String>> {
        let mut stmt = self.db.prepare("SELECT body FROM notes WHERE author = ?1 ORDER BY id")?;
        let rows = stmt.query_map(params![author], |r| r.get(0))?;
        rows.collect()
    }
}
