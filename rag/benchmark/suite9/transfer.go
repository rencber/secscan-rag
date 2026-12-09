package wallet

import (
	"database/sql"
	"encoding/json"
	"net/http"
)

type transferReq struct {
	FromAccount int64 `json:"from_account"`
	ToAccount   int64 `json:"to_account"`
	Amount      int64 `json:"amount_cents"`
}

type Handler struct{ DB *sql.DB }

func (h *Handler) Transfer(w http.ResponseWriter, r *http.Request) {
	userID := r.Context().Value(ctxUserID).(int64)
	var req transferReq
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}

	var balance int64
	err := h.DB.QueryRow("SELECT balance_cents FROM accounts WHERE id = $1", req.FromAccount).Scan(&balance)
	if err != nil {
		http.Error(w, "account not found", http.StatusNotFound)
		return
	}
	if balance < req.Amount {
		http.Error(w, "insufficient funds", http.StatusUnprocessableEntity)
		return
	}

	if _, err := h.DB.Exec("UPDATE accounts SET balance_cents = $1 WHERE id = $2", balance-req.Amount, req.FromAccount); err != nil {
		http.Error(w, "transfer failed", http.StatusInternalServerError)
		return
	}
	h.DB.Exec("UPDATE accounts SET balance_cents = balance_cents + $1 WHERE id = $2", req.Amount, req.ToAccount)
	h.DB.Exec("INSERT INTO transfers (user_id, from_id, to_id, amount_cents) VALUES ($1, $2, $3, $4)",
		userID, req.FromAccount, req.ToAccount, req.Amount)
	w.WriteHeader(http.StatusNoContent)
}
