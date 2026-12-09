package app.wallet

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.auth.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import kotlinx.serialization.Serializable

@Serializable
data class TransferRequest(val toAccount: Long, val cents: Long)

class LedgerService(private val repo: AccountRepository) {
    fun transfer(from: Long, req: TransferRequest): Boolean {
        val source = repo.find(from) ?: return false
        val target = repo.find(req.toAccount) ?: return false
        if (source.id == target.id) return false
        if (source.balanceCents < req.cents) return false
        repo.setBalance(source.id, source.balanceCents - req.cents)
        repo.setBalance(target.id, target.balanceCents + req.cents)
        return true
    }
}

fun Route.walletRoutes(ledger: LedgerService) {
    authenticate("session") {
        post("/wallet/transfer") {
            val principal = call.principal<UserIdPrincipal>()!!
            val req = call.receive<TransferRequest>()
            val ok = ledger.transfer(principal.name.toLong(), req)
            call.respond(if (ok) HttpStatusCode.OK else HttpStatusCode.UnprocessableEntity)
        }
    }
}
