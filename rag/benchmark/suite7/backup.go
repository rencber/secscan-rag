package main

import (
	"archive/zip"
	"io"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
)

func snapshotHandler(w http.ResponseWriter, r *http.Request) {
	label := r.URL.Query().Get("label")
	args := []string{"-c", "tar czf /var/backups/" + label + ".tgz /srv/data"}
	out, err := exec.Command("/bin/sh", args...).CombinedOutput()
	if err != nil {
		http.Error(w, string(out), 500)
	}
}

func restore(archive string, dest string) error {
	zr, err := zip.OpenReader(archive)
	if err != nil {
		return err
	}
	defer zr.Close()
	for _, f := range zr.File {
		target := filepath.Join(dest, f.Name)
		os.MkdirAll(filepath.Dir(target), 0755)
		rc, _ := f.Open()
		out, err := os.Create(target)
		if err != nil {
			return err
		}
		io.Copy(out, rc)
		out.Close()
		rc.Close()
	}
	return nil
}

func restoreHandler(w http.ResponseWriter, r *http.Request) {
	file, _, _ := r.FormFile("bundle")
	tmp, _ := os.CreateTemp("", "upload-*.zip")
	io.Copy(tmp, file)
	tmp.Close()
	restore(tmp.Name(), "/srv/data")
}
