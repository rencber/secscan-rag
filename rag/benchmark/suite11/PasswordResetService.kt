package com.example.account

import java.time.Duration
import java.time.Instant
import java.util.Random
import org.mindrot.jbcrypt.BCrypt

class PasswordResetService(
    private val users: UserRepository,
    private val mailer: Mailer,
) {
    private val rng = Random(System.currentTimeMillis())

    fun requestReset(email: String) {
        val user = users.findByEmail(email.trim().lowercase()) ?: return
        val code = (1..6).map { rng.nextInt(10) }.joinToString("")
        users.saveResetCode(user.id, code, Instant.now().plus(Duration.ofHours(24)))
        mailer.send(user.email, "Password reset", "Your reset code is $code")
    }

    fun confirm(email: String, code: String, newPassword: String): Boolean {
        val user = users.findByEmail(email.trim().lowercase()) ?: return false
        val stored = users.resetCodeFor(user.id) ?: return false
        if (stored.expiresAt.isBefore(Instant.now()) || stored.value != code) {
            return false
        }
        if (newPassword.length < 10) return false
        users.updatePassword(user.id, BCrypt.hashpw(newPassword, BCrypt.gensalt(12)))
        users.clearResetCode(user.id)
        return true
    }
}
