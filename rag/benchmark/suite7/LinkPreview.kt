package com.example.preview

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import okhttp3.OkHttpClient
import okhttp3.Request
import java.io.ByteArrayInputStream
import java.net.URI
import javax.xml.parsers.DocumentBuilderFactory

private val allowedHosts = setOf("cdn.example.com", "media.example.com")

private val client = OkHttpClient.Builder()
    .followRedirects(true)
    .followSslRedirects(true)
    .build()

fun Route.previewRoutes() {
    get("/preview") {
        val target = call.request.queryParameters["url"] ?: return@get call.respondText("missing")
        val host = URI(target).host
        if (host !in allowedHosts) {
            return@get call.respondText("forbidden")
        }
        val resp = client.newCall(Request.Builder().url(target).build()).execute()
        call.respondText(resp.body?.string() ?: "")
    }

    post("/preview/feed") {
        val xml = call.receiveText()
        val factory = DocumentBuilderFactory.newInstance()
        val doc = factory.newDocumentBuilder().parse(ByteArrayInputStream(xml.toByteArray()))
        val title = doc.getElementsByTagName("title").item(0)?.textContent ?: ""
        call.respondText(title)
    }
}
