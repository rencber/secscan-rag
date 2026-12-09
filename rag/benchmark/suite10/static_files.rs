use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

pub struct DocRoot {
    root: PathBuf,
}

impl DocRoot {
    pub fn new(root: &Path) -> std::io::Result<Self> {
        Ok(DocRoot { root: root.canonicalize()? })
    }

    pub fn read(&self, requested: &str) -> Option<Vec<u8>> {
        let candidate = self.root.join(requested.trim_start_matches('/'));
        let resolved = candidate.canonicalize().ok()?;
        if !resolved.starts_with(&self.root) {
            return None;
        }
        fs::read(resolved).ok()
    }

    pub fn word_count(&self, requested: &str) -> Option<String> {
        let resolved = self.root.join(requested).canonicalize().ok()?;
        if !resolved.starts_with(&self.root) || !resolved.is_file() {
            return None;
        }
        let output = Command::new("wc").arg("-w").arg("--").arg(&resolved).output().ok()?;
        Some(String::from_utf8_lossy(&output.stdout).trim().to_string())
    }
}
