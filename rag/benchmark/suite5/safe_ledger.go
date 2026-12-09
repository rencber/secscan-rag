// Reviewed: no known vulnerabilities (false-positive control).
package ledger

import (
	"errors"
	"sync"
)

type Wallet struct {
	mu      sync.Mutex
	Balance int64
}

func (w *Wallet) Withdraw(amount int64) error {
	if amount <= 0 {
		return errors.New("invalid amount")
	}
	w.mu.Lock()
	defer w.mu.Unlock()
	if w.Balance < amount {
		return errors.New("insufficient funds")
	}
	w.Balance -= amount
	return nil
}
