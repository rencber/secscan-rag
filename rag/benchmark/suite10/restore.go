package backup

import (
	"archive/zip"
	"io"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
)

func RestoreHandler(w http.ResponseWriter, r *http.Request) {
	dest := "/var/lib/app/restore"
	zr, err := zip.NewReader(readerAt(r), r.ContentLength)
	if err != nil {
		http.Error(w, "bad archive", http.StatusBadRequest)
		return
	}
	for _, f := range zr.File {
		target := filepath.Join(dest, f.Name)
		os.MkdirAll(filepath.Dir(target), 0o755)
		src, err := f.Open()
		if err != nil {
			continue
		}
		out, _ := os.Create(target)
		io.Copy(out, src)
		out.Close()
		src.Close()
	}
	label := r.URL.Query().Get("label")
	cmd := exec.Command("sh", "-c", "tar czf /var/backups/snap.tgz -C "+dest+" . && logger restored "+label)
	if err := cmd.Run(); err != nil {
		http.Error(w, "snapshot failed", http.StatusInternalServerError)
		return
	}
	w.WriteHeader(http.StatusNoContent)
}
