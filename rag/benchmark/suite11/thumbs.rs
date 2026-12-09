use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

const UPLOAD_DIR: &str = "/var/app/uploads";
const THUMB_DIR: &str = "/var/app/thumbs";

fn safe_name(name: &str) -> Option<&str> {
    let ok = !name.is_empty()
        && name.len() <= 64
        && name.chars().all(|c| c.is_ascii_alphanumeric() || c == '-' || c == '_' || c == '.')
        && !name.starts_with('.');
    if ok { Some(name) } else { None }
}

pub fn make_thumbnail(user_name: &str, size: u32) -> Result<PathBuf, String> {
    let name = safe_name(user_name).ok_or("bad name")?;
    let size = size.clamp(16, 512);
    let base = fs::canonicalize(UPLOAD_DIR).map_err(|e| e.to_string())?;
    let src = fs::canonicalize(base.join(name)).map_err(|e| e.to_string())?;
    if !src.starts_with(&base) {
        return Err("outside upload dir".into());
    }
    let dst = Path::new(THUMB_DIR).join(format!("{}.png", name));
    let status = Command::new("convert")
        .arg(&src)
        .arg("-thumbnail")
        .arg(format!("{}x{}", size, size))
        .arg(&dst)
        .status()
        .map_err(|e| e.to_string())?;
    if status.success() { Ok(dst) } else { Err("convert failed".into()) }
}
