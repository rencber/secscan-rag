use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

pub struct Thumbnailer {
    root: PathBuf,
}

impl Thumbnailer {
    pub fn new(root: &Path) -> std::io::Result<Self> {
        Ok(Self { root: fs::canonicalize(root)? })
    }

    fn resolve(&self, user_path: &str) -> Option<PathBuf> {
        let candidate = fs::canonicalize(self.root.join(user_path)).ok()?;
        if candidate.starts_with(&self.root) && candidate.is_file() {
            Some(candidate)
        } else {
            None
        }
    }

    pub fn render(&self, user_path: &str, width: u32) -> Result<Vec<u8>, String> {
        let src = self.resolve(user_path).ok_or("not found")?;
        let width = width.clamp(16, 2048);
        let output = Command::new("convert")
            .arg(&src)
            .arg("-resize")
            .arg(format!("{}x", width))
            .arg("png:-")
            .output()
            .map_err(|e| e.to_string())?;
        if !output.status.success() {
            return Err("convert failed".into());
        }
        Ok(output.stdout)
    }
}
