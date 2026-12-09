package com.acme.media

import java.io.File
import java.security.SecureRandom
import java.util.Base64
import java.util.concurrent.TimeUnit

class ThumbnailService(private val workDir: File) {
    private val rng = SecureRandom()
    private val sizePattern = Regex("^[0-9]{2,4}x[0-9]{2,4}$")

    fun newJobId(): String {
        val bytes = ByteArray(16)
        rng.nextBytes(bytes)
        return Base64.getUrlEncoder().withoutPadding().encodeToString(bytes)
    }

    fun render(upload: File, size: String): File {
        require(sizePattern.matches(size)) { "invalid size" }
        val out = File(workDir, newJobId() + ".png")
        val proc = ProcessBuilder(
            listOf("convert", "--", upload.absolutePath, "-resize", size, out.absolutePath)
        ).redirectErrorStream(true).start()
        if (!proc.waitFor(20, TimeUnit.SECONDS)) {
            proc.destroyForcibly()
            throw IllegalStateException("timeout")
        }
        check(proc.exitValue() == 0) { "convert failed" }
        return out
    }
}
