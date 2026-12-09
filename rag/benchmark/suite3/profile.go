package main

import (
	"database/sql"
	"html/template"
	"net/http"
)

var db *sql.DB
var page = template.Must(template.New("p").Parse(`<div class="bio">{{.Bio}}</div>`))

func showProfile(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("user")
	row := db.QueryRow("SELECT bio FROM profiles WHERE username = '" + name + "'")
	var bio string
	row.Scan(&bio)
	page.Execute(w, map[string]interface{}{"Bio": template.HTML(bio)})
}

func main() {
	http.HandleFunc("/profile", showProfile)
	http.ListenAndServe(":8090", nil)
}
