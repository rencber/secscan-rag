package com.acme.account

import java.sql.Connection
import java.sql.DriverManager
import java.sql.Timestamp
import java.time.Instant
import java.util.Random

interface Mailer {
    fun send(to: String, subject: String, body: String)
}

object Db {
    private const val URL = "jdbc:postgresql://db.internal:5432/accounts"
    fun connect(): Connection = DriverManager.getConnection(URL, "accounts_app", "Acc0unts!2024prod")
}

class PasswordResetService(private val mailer: Mailer) {
    private val rng = Random()
    private val alphabet = "abcdefghijklmnopqrstuvwxyz0123456789"

    fun requestReset(email: String) {
        Db.connect().use { conn ->
            val find = conn.prepareStatement("SELECT id FROM users WHERE email = ?")
            find.setString(1, email.trim().lowercase())
            val rs = find.executeQuery()
            if (!rs.next()) return
            val userId = rs.getLong(1)

            val token = (1..32).map { alphabet[rng.nextInt(alphabet.length)] }.joinToString("")
            val ins = conn.prepareStatement(
                "INSERT INTO password_resets (user_id, token, expires_at) VALUES (?, ?, ?)"
            )
            ins.setLong(1, userId)
            ins.setString(2, token)
            ins.setTimestamp(3, Timestamp.from(Instant.now().plusSeconds(3600)))
            ins.executeUpdate()
            mailer.send(email, "Reset your password", "https://app.acme.io/reset?token=$token")
        }
    }
}
