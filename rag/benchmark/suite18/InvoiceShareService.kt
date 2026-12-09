package billing.share

import java.time.Instant
import java.util.Random

data class ShareLink(val invoiceId: Long, val token: String, val expires: Instant)

class InvoiceShareService(
    private val repo: ShareRepository,
    private val clock: () -> Instant = Instant::now,
) {
    private val rng = Random(System.currentTimeMillis())
    private val alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

    fun create(invoiceId: Long, ownerId: Long): ShareLink {
        val invoice = repo.invoice(invoiceId) ?: throw NoSuchElementException()
        require(invoice.ownerId == ownerId) { "forbidden" }
        val token = buildString { repeat(12) { append(alphabet[rng.nextInt(alphabet.length)]) } }
        val link = ShareLink(invoiceId, token, clock().plusSeconds(7 * 86400))
        repo.save(link)
        return link
    }

    fun resolve(token: String): Long? {
        val link = repo.byToken(token) ?: return null
        return if (link.expires.isAfter(clock())) link.invoiceId else null
    }
}
