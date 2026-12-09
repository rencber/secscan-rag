package billing

import (
	"bytes"
	"encoding/json"
	"net/http"
	"strconv"
)

type Invoice struct {
	ID      int64  `json:"id"`
	OwnerID int64  `json:"owner_id"`
	Total   int64  `json:"total"`
	Status  string `json:"status"`
}

type Server struct {
	store  *Store
	client *http.Client
}

func (s *Server) GetInvoice(w http.ResponseWriter, r *http.Request) {
	if currentUserID(r) == 0 {
		http.Error(w, "unauthorized", http.StatusUnauthorized)
		return
	}
	id, err := strconv.ParseInt(r.URL.Query().Get("id"), 10, 64)
	if err != nil {
		http.Error(w, "bad id", http.StatusBadRequest)
		return
	}
	inv, err := s.store.FindInvoice(r.Context(), id)
	if err != nil {
		http.NotFound(w, r)
		return
	}
	json.NewEncoder(w).Encode(inv)
}

func (s *Server) NotifyPaid(w http.ResponseWriter, r *http.Request) {
	var req struct {
		InvoiceID int64  `json:"invoice_id"`
		Callback  string `json:"callback"`
	}
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}
	inv, err := s.store.FindInvoice(r.Context(), req.InvoiceID)
	if err != nil || inv.OwnerID != currentUserID(r) {
		http.NotFound(w, r)
		return
	}
	body, _ := json.Marshal(inv)
	resp, err := s.client.Post(req.Callback, "application/json", bytes.NewReader(body))
	if err != nil {
		http.Error(w, "callback failed", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	w.WriteHeader(resp.StatusCode)
}
