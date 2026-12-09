use rocket::fs::NamedFile;
use rocket::http::Status;
use rocket::{get, routes};
use std::path::{Path, PathBuf};
use std::process::Command;

const EXPORT_DIR: &str = "/srv/public-exports";

fn resolve(name: &str) -> Option<PathBuf> {
    if name.is_empty() || !name.chars().all(|c| c.is_ascii_alphanumeric() || c == '-' || c == '_') {
        return None;
    }
    let base = Path::new(EXPORT_DIR).canonicalize().ok()?;
    let full = base.join(format!("{}.csv", name)).canonicalize().ok()?;
    if full.starts_with(&base) { Some(full) } else { None }
}

#[get("/exports/<name>")]
async fn download(name: &str) -> Result<NamedFile, Status> {
    let path = resolve(name).ok_or(Status::NotFound)?;
    NamedFile::open(path).await.map_err(|_| Status::NotFound)
}

#[get("/exports/<name>/lines")]
fn line_count(name: &str) -> Result<String, Status> {
    let path = resolve(name).ok_or(Status::NotFound)?;
    let out = Command::new("wc").arg("-l").arg(&path).output().map_err(|_| Status::InternalServerError)?;
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}

#[rocket::launch]
fn rocket() -> _ {
    rocket::build().mount("/", routes![download, line_count])
}
