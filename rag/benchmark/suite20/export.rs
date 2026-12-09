use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

pub struct ExportRequest {
    pub project: String,
    pub file: String,
}

fn safe_join(root: &Path, rel: &str) -> Option<PathBuf> {
    let root = fs::canonicalize(root).ok()?;
    let candidate = fs::canonicalize(root.join(rel)).ok()?;
    if candidate.starts_with(&root) { Some(candidate) } else { None }
}

pub fn export_archive(root: &Path, req: &ExportRequest) -> Result<Vec<u8>, String> {
    if req.project.is_empty() || !req.project.chars().all(|c| c.is_ascii_alphanumeric() || c == '-') {
        return Err("invalid project".into());
    }
    let src = safe_join(&root.join(&req.project), &req.file).ok_or("invalid path")?;
    let out = Command::new("tar")
        .arg("-czf")
        .arg("-")
        .arg("--")
        .arg(&src)
        .output()
        .map_err(|e| e.to_string())?;
    if !out.status.success() {
        return Err(String::from_utf8_lossy(&out.stderr).into_owned());
    }
    Ok(out.stdout)
}
