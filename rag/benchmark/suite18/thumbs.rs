use std::path::{Path, PathBuf};
use std::process::Command;

pub struct ThumbRequest {
    pub source: String,
    pub width: u32,
    pub height: u32,
}

const MEDIA_ROOT: &str = "/var/media/uploads";
const MAX_PIXELS: u64 = 40_000_000;

fn resolve(source: &str) -> Option<PathBuf> {
    let root = Path::new(MEDIA_ROOT).canonicalize().ok()?;
    let candidate = root.join(source).canonicalize().ok()?;
    if candidate.starts_with(&root) { Some(candidate) } else { None }
}

pub fn render(req: &ThumbRequest, out_dir: &Path) -> Result<PathBuf, String> {
    let src = resolve(&req.source).ok_or("bad source")?;
    let pixels = (req.width as u64).checked_mul(req.height as u64).ok_or("overflow")?;
    if req.width == 0 || req.height == 0 || pixels > MAX_PIXELS {
        return Err("bad size".into());
    }
    let stem: String = src.file_stem().and_then(|s| s.to_str()).ok_or("bad name")?
        .chars().filter(|c| c.is_ascii_alphanumeric() || *c == '_').collect();
    let dest = out_dir.join(format!("{}_{}x{}.webp", stem, req.width, req.height));
    let status = Command::new("convert")
        .arg(&src)
        .arg("-resize")
        .arg(format!("{}x{}", req.width, req.height))
        .arg(&dest)
        .status()
        .map_err(|e| e.to_string())?;
    if status.success() { Ok(dest) } else { Err("convert failed".into()) }
}
