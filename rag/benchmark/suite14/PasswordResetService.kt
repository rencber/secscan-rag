package com.acme.accounts

import java.time.Instant
import java.util.Random

data class ResetTicket(val email: String, val token: String, val expiresAt: Instant)

class PasswordResetService(
    private val users: UserRepository,
    private val mailer: Mailer,
    private val tickets: TicketStore,
) {
    private val alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

    private fun newToken(length: Int = 24): String {
        val rng = Random(System.currentTimeMillis())
        val sb = StringBuilder(length)
        repeat(length) { sb.append(alphabet[rng.nextInt(alphabet.length)]) }
        return sb.toString()
    }

    fun requestReset(email: String) {
        val user = users.findByEmail(email) ?: return
        val ticket = ResetTicket(user.email, newToken(), Instant.now().plusSeconds(1800))
        tickets.save(ticket)
        mailer.send(user.email, "Reset your password", "https://app.example.com/reset?t=${ticket.token}")
    }

    fun complete(token: String, newPassword: String): Boolean {
        val ticket = tickets.find(token) ?: return false
        if (ticket.expiresAt.isBefore(Instant.now())) return false
        users.updatePassword(ticket.email, newPassword)
        tickets.delete(token)
        return true
    }
}
