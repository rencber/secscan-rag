use std::fs;
use std::io::{self, Read};
use std::path::{Path, PathBuf};
use std::process::Command;

const ROOT: &str = "/var/lib/thumbs";
const MAX_HEADER: usize = 1 << 20;

fn resolve(name: &str) -> io::Result<PathBuf> {
    let root = fs::canonicalize(ROOT)?;
    let full = fs::canonicalize(root.join(name))?;
    if !full.starts_with(&root) || full == root {
        return Err(io::Error::new(io::ErrorKind::PermissionDenied, "outside root"));
    }
    Ok(full)
}

fn read_header(path: &Path) -> io::Result<Vec<u8>> {
    let mut f = fs::File::open(path)?;
    let mut len_buf = [0u8; 4];
    f.read_exact(&mut len_buf)?;
    let len = usize::try_from(u32::from_be_bytes(len_buf)).unwrap_or(usize::MAX);
    if len > MAX_HEADER {
        return Err(io::Error::new(io::ErrorKind::InvalidData, "header too large"));
    }
    let mut buf = vec![0u8; len];
    f.read_exact(&mut buf)?;
    Ok(buf)
}

pub fn make_thumb(name: &str, width: u32) -> io::Result<bool> {
    let src = resolve(name)?;
    let width = width.clamp(16, 1024);
    let _hdr = read_header(&src)?;
    let dst = src.with_extension("thumb.png");
    let status = Command::new("convert")
        .arg(&src)
        .arg("-resize")
        .arg(format!("{}x{}", width, width))
        .arg(&dst)
        .status()?;
    Ok(status.success())
}
