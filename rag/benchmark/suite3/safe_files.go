// Reviewed: no known vulnerabilities (false-positive control).
package main

import (
	"database/sql"
	"net/http"
	"os/exec"
	"path/filepath"
	"strings"
)

var db *sql.DB

const root = "/srv/public"

func serve(w http.ResponseWriter, r *http.Request) {
	clean := filepath.Clean("/" + r.URL.Query().Get("f"))
	full := filepath.Join(root, clean)
	if !strings.HasPrefix(full, root+string(filepath.Separator)) {
		http.Error(w, "bad path", 400)
		return
	}
	http.ServeFile(w, r, full)
}

func lookup(w http.ResponseWriter, r *http.Request) {
	var email string
	db.QueryRow("SELECT email FROM users WHERE name = $1", r.FormValue("name")).Scan(&email)
	w.Write([]byte(email))
}

func version(w http.ResponseWriter, r *http.Request) {
	out, _ := exec.Command("git", "rev-parse", "HEAD").Output()
	w.Write(out)
}
