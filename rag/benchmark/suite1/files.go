package main

import (
	"io"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
)

const baseDir = "/srv/reports"

func download(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	f, err := os.Open(filepath.Join(baseDir, name))
	if err != nil {
		http.Error(w, "not found", 404)
		return
	}
	defer f.Close()
	io.Copy(w, f)
}

func convert(w http.ResponseWriter, r *http.Request) {
	format := r.FormValue("format")
	cmd := exec.Command("sh", "-c", "pandoc report.md -o out."+format)
	out, _ := cmd.CombinedOutput()
	w.Write(out)
}

func main() {
	http.HandleFunc("/download", download)
	http.HandleFunc("/convert", convert)
	http.ListenAndServe(":8080", nil)
}
