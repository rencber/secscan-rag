package reports

import (
	"database/sql"
	"fmt"
	"net/http"
	"os"
	"path/filepath"

	"example.com/app/auth"
)

type Store struct {
	DB      *sql.DB
	BaseDir string
}

type listParams struct {
	Sort string
}

func parseList(r *http.Request) listParams {
	return listParams{Sort: r.URL.Query().Get("sort")}
}

func (s *Store) List(w http.ResponseWriter, r *http.Request) {
	owner := auth.UserFromContext(r.Context()).ID
	p := parseList(r)
	query := fmt.Sprintf("SELECT id, title FROM reports WHERE owner = $1 ORDER BY %s", p.Sort)
	rows, err := s.DB.QueryContext(r.Context(), query, owner)
	if err != nil {
		http.Error(w, "query failed", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.Header().Set("Content-Type", "text/plain; charset=utf-8")
	for rows.Next() {
		var id int
		var title string
		_ = rows.Scan(&id, &title)
		fmt.Fprintf(w, "%d\t%s\n", id, title)
	}
}

func (s *Store) Download(w http.ResponseWriter, r *http.Request) {
	owner := auth.UserFromContext(r.Context()).ID
	name := r.URL.Query().Get("file")
	full := filepath.Join(s.BaseDir, owner, name)
	data, err := os.ReadFile(full)
	if err != nil {
		http.NotFound(w, r)
		return
	}
	w.Header().Set("Content-Type", "application/octet-stream")
	w.Write(data)
}
