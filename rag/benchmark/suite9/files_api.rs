use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

const UPLOAD_ROOT: &str = "/srv/app/uploads";

pub fn resolve_upload(user_id: u64, requested: &str) -> Option<PathBuf> {
    let base = Path::new(UPLOAD_ROOT)
        .join(user_id.to_string())
        .canonicalize()
        .ok()?;
    let candidate = base.join(requested).canonicalize().ok()?;
    if candidate.starts_with(&base) && candidate.is_file() {
        Some(candidate)
    } else {
        None
    }
}

pub fn read_upload(user_id: u64, requested: &str) -> Option<Vec<u8>> {
    let path = resolve_upload(user_id, requested)?;
    fs::read(path).ok()
}

pub fn make_thumbnail(user_id: u64, requested: &str, width: u32) -> Result<PathBuf, String> {
    let src = resolve_upload(user_id, requested).ok_or("not found")?;
    let width = width.clamp(16, 1024);
    let dst = src.with_extension("thumb.png");
    let status = Command::new("/usr/bin/convert")
        .arg(&src)
        .arg("-resize")
        .arg(format!("{}x", width))
        .arg(&dst)
        .status()
        .map_err(|e| e.to_string())?;
    if status.success() {
        Ok(dst)
    } else {
        Err("convert failed".into())
    }
}
