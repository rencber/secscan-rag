use actix_web::{get, web, HttpResponse, Responder};
use serde::Deserialize;
use std::path::{Path, PathBuf};
use std::process::Command;

const MEDIA_ROOT: &str = "/srv/media";

#[derive(Deserialize)]
struct ThumbQuery {
    file: String,
    width: u32,
}

fn resolve_media(file: &str) -> Option<PathBuf> {
    let root = Path::new(MEDIA_ROOT).canonicalize().ok()?;
    let candidate = root.join(file).canonicalize().ok()?;
    if candidate.starts_with(&root) && candidate.is_file() {
        Some(candidate)
    } else {
        None
    }
}

#[get("/thumb")]
async fn thumb(q: web::Query<ThumbQuery>) -> impl Responder {
    let width = q.width.clamp(16, 1024);
    let Some(src) = resolve_media(&q.file) else {
        return HttpResponse::NotFound().finish();
    };
    let output = Command::new("convert")
        .arg(&src)
        .arg("-resize")
        .arg(format!("{}x", width))
        .arg("png:-")
        .output();
    match output {
        Ok(o) if o.status.success() => HttpResponse::Ok().content_type("image/png").body(o.stdout),
        _ => HttpResponse::InternalServerError().finish(),
    }
}
