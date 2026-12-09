package preview

import (
	"encoding/json"
	"io"
	"net/http"
	"os"
	"path/filepath"
)

type previewRequest struct {
	Source string `json:"source"`
	Theme  string `json:"theme"`
}

var themeRoot = "/srv/preview/themes"

func loadTheme(name string) ([]byte, error) {
	return os.ReadFile(filepath.Join(themeRoot, name))
}

func Handle(w http.ResponseWriter, r *http.Request) {
	var req previewRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}
	css, err := loadTheme(req.Theme)
	if err != nil {
		http.Error(w, "unknown theme", http.StatusNotFound)
		return
	}
	resp, err := http.Get(req.Source)
	if err != nil {
		http.Error(w, "fetch failed", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(io.LimitReader(resp.Body, 1<<20))
	w.Header().Set("Content-Type", "text/plain")
	w.Write(css)
	w.Write(body)
}
