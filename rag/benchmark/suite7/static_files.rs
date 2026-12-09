use std::fs;
use std::io;
use std::path::{Path, PathBuf};

const ROOT: &str = "/srv/app/public";

fn resolve(requested: &str) -> io::Result<PathBuf> {
    let root = fs::canonicalize(ROOT)?;
    let joined = root.join(requested.trim_start_matches('/'));
    let full = fs::canonicalize(&joined)?;
    if !full.starts_with(&root) {
        return Err(io::Error::new(io::ErrorKind::PermissionDenied, "outside root"));
    }
    Ok(full)
}

pub fn serve(requested: &str) -> io::Result<Vec<u8>> {
    let path = resolve(requested)?;
    if !path.is_file() {
        return Err(io::Error::new(io::ErrorKind::NotFound, "not a file"));
    }
    fs::read(&path)
}

pub fn content_type(path: &Path) -> &'static str {
    match path.extension().and_then(|e| e.to_str()) {
        Some("html") => "text/html",
        Some("css") => "text/css",
        Some("js") => "application/javascript",
        _ => "application/octet-stream",
    }
}
