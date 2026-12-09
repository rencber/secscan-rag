package plugins

import (
	"archive/zip"
	"io"
	"net/http"
	"os"
	"path/filepath"

	"example.com/app/auth"
)

const pluginRoot = "/var/lib/app/plugins"

func InstallHandler(w http.ResponseWriter, r *http.Request) {
	if !auth.IsAdmin(r) {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	if err := r.ParseMultipartForm(32 << 20); err != nil {
		http.Error(w, "bad form", http.StatusBadRequest)
		return
	}
	f, hdr, err := r.FormFile("bundle")
	if err != nil {
		http.Error(w, "missing bundle", http.StatusBadRequest)
		return
	}
	defer f.Close()
	zr, err := zip.NewReader(f, hdr.Size)
	if err != nil {
		http.Error(w, "bad archive", http.StatusBadRequest)
		return
	}
	dest := filepath.Join(pluginRoot, filepath.Base(r.FormValue("name")))
	for _, entry := range zr.File {
		target := filepath.Join(dest, entry.Name)
		if entry.FileInfo().IsDir() {
			os.MkdirAll(target, 0o755)
			continue
		}
		os.MkdirAll(filepath.Dir(target), 0o755)
		rc, err := entry.Open()
		if err != nil {
			continue
		}
		out, err := os.OpenFile(target, os.O_CREATE|os.O_WRONLY|os.O_TRUNC, 0o644)
		if err == nil {
			io.Copy(out, rc)
			out.Close()
		}
		rc.Close()
	}
	w.WriteHeader(http.StatusCreated)
}
