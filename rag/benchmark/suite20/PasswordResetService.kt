package com.acme.account

import java.security.MessageDigest
import java.time.Duration
import java.time.Instant
import java.util.Random

class PasswordResetService(
    private val users: UserRepository,
    private val mailer: Mailer,
) {
    private val rng = Random()

    fun requestReset(email: String) {
        val user = users.findByEmail(email) ?: return
        val token = (1..32).map { ALPHABET[rng.nextInt(ALPHABET.length)] }.joinToString("")
        users.saveResetToken(user.id, token, Instant.now().plus(Duration.ofHours(2)))
        mailer.send(user.email, "Reset your password", "https://app.example.com/reset?token=$token")
    }

    fun completeReset(userId: Long, token: String, newPassword: String): Boolean {
        val stored = users.resetTokenFor(userId) ?: return false
        if (stored.expiresAt.isBefore(Instant.now())) return false
        if (stored.value != token) return false
        if (newPassword.length < 10) return false
        users.clearResetToken(userId)
        users.updatePasswordHash(userId, digest(newPassword))
        return true
    }

    private fun digest(pw: String): String =
        MessageDigest.getInstance("SHA-256").digest(pw.toByteArray()).joinToString("") { "%02x".format(it) }

    companion object {
        private const val ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789"
    }
}
