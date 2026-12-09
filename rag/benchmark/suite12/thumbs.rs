use std::collections::hash_map::DefaultHasher;
use std::fs;
use std::hash::{Hash, Hasher};
use std::io;
use std::path::{Path, PathBuf};
use std::process::Command;

pub struct ThumbService {
    root: PathBuf,
    cache: PathBuf,
}

impl ThumbService {
    pub fn new(root: &Path, cache: &Path) -> io::Result<Self> {
        Ok(Self { root: root.canonicalize()?, cache: cache.canonicalize()? })
    }

    fn resolve(&self, rel: &str) -> io::Result<PathBuf> {
        let full = self.root.join(rel).canonicalize()?;
        if !full.starts_with(&self.root) {
            return Err(io::Error::new(io::ErrorKind::PermissionDenied, "outside root"));
        }
        Ok(full)
    }

    pub fn thumbnail(&self, rel: &str, width: u32) -> io::Result<Vec<u8>> {
        let src = self.resolve(rel)?;
        let width = width.clamp(16, 1024);
        let mut h = DefaultHasher::new();
        src.hash(&mut h);
        let dst = self.cache.join(format!("{:016x}-{}.png", h.finish(), width));
        let status = Command::new("/usr/bin/convert")
            .arg(&src)
            .arg("-thumbnail")
            .arg(format!("{}x", width))
            .arg(&dst)
            .status()?;
        if !status.success() {
            return Err(io::Error::new(io::ErrorKind::Other, "convert failed"));
        }
        fs::read(&dst)
    }
}
