use axum::{
    extract::{Path, State},
    http::StatusCode,
    response::IntoResponse,
};
use sqlx::PgPool;
use std::{path::PathBuf, sync::Arc};

pub struct AppState {
    pub pool: PgPool,
    pub root: PathBuf,
}

pub async fn download(
    State(state): State<Arc<AppState>>,
    user: crate::auth::CurrentUser,
    Path((doc_id, name)): Path<(i64, String)>,
) -> Result<impl IntoResponse, StatusCode> {
    let owner: Option<(i64,)> = sqlx::query_as("SELECT owner_id FROM documents WHERE id = $1 AND owner_id = $2")
        .bind(doc_id)
        .bind(user.id)
        .fetch_optional(&state.pool)
        .await
        .map_err(|_| StatusCode::INTERNAL_SERVER_ERROR)?;
    if owner.is_none() {
        return Err(StatusCode::NOT_FOUND);
    }
    let base = state.root.join(doc_id.to_string()).canonicalize().map_err(|_| StatusCode::NOT_FOUND)?;
    let full = base.join(&name).canonicalize().map_err(|_| StatusCode::NOT_FOUND)?;
    if !full.starts_with(&base) {
        return Err(StatusCode::FORBIDDEN);
    }
    let bytes = tokio::fs::read(&full).await.map_err(|_| StatusCode::NOT_FOUND)?;
    Ok(bytes)
}
