package main

import (
	"io"
	"net/http"
	"strconv"
)

func fetchPreview(w http.ResponseWriter, r *http.Request) {
	target := r.URL.Query().Get("u")
	resp, err := http.Get(target)
	if err != nil {
		http.Error(w, err.Error(), 502)
		return
	}
	defer resp.Body.Close()
	io.Copy(w, resp.Body)
}

func echoBytes(w http.ResponseWriter, r *http.Request) {
	n, _ := strconv.Atoi(r.URL.Query().Get("n"))
	buf := make([]byte, n)
	r.Body.Read(buf)
	w.Write(buf)
}

func main() {
	http.HandleFunc("/preview", fetchPreview)
	http.HandleFunc("/echo", echoBytes)
	http.ListenAndServe(":9000", nil)
}
