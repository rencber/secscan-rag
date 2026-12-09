package app.routes

import com.auth0.jwt.JWT
import io.ktor.http.HttpStatusCode
import io.ktor.server.application.ApplicationCall
import io.ktor.server.application.call
import io.ktor.server.response.respond
import io.ktor.server.routing.Route
import io.ktor.server.routing.get
import io.ktor.server.routing.post

data class Caller(val id: String, val role: String)

interface AccountStore {
    fun all(): List<String>
    fun disable(id: String, by: String)
}

fun ApplicationCall.caller(): Caller? {
    val raw = request.headers["Authorization"]?.removePrefix("Bearer ") ?: return null
    val jwt = runCatching { JWT.decode(raw) }.getOrNull() ?: return null
    return Caller(jwt.subject, jwt.getClaim("role").asString() ?: "user")
}

fun Route.adminRoutes(store: AccountStore) {
    get("/admin/accounts") {
        val who = call.caller()
        if (who?.role != "admin") return@get call.respond(HttpStatusCode.Forbidden)
        call.respond(store.all())
    }
    post("/admin/accounts/{id}/disable") {
        val who = call.caller() ?: return@post call.respond(HttpStatusCode.Unauthorized)
        store.disable(call.parameters["id"]!!, by = who.id)
        call.respond(HttpStatusCode.NoContent)
    }
}
