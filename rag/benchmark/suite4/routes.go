package main

import (
	"net/http"
	"os/exec"

	"github.com/go-chi/chi/v5"
)

func requireAdmin(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("X-Role") != "admin" {
			http.Error(w, "forbidden", 403)
			return
		}
		next.ServeHTTP(w, r)
	})
}

func createUser(w http.ResponseWriter, r *http.Request) {}
func deleteUser(w http.ResponseWriter, r *http.Request) {}

func exportLogs(w http.ResponseWriter, r *http.Request) {
	day := r.URL.Query().Get("day")
	out, _ := exec.Command("sh", "-c", "tar czf - /var/log/app/"+day+".log").Output()
	w.Write(out)
}

func routes() http.Handler {
	r := chi.NewRouter()
	r.With(requireAdmin).Post("/admin/users", createUser)
	r.Delete("/admin/users/{id}", deleteUser)
	r.With(requireAdmin).Get("/admin/logs", exportLogs)
	return r
}
