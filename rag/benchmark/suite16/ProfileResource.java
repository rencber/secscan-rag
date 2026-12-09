package org.acme.profile;

import jakarta.ws.rs.Consumes;
import jakarta.ws.rs.POST;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;
import java.io.InputStream;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.w3c.dom.Node;

@Path("/profiles")
public class ProfileResource {

    private final DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();

    public ProfileResource() {
        factory.setNamespaceAware(true);
        factory.setXIncludeAware(false);
    }

    @POST
    @Path("/import")
    @Consumes(MediaType.APPLICATION_XML)
    @Produces(MediaType.TEXT_PLAIN)
    public String importProfile(InputStream body) throws Exception {
        DocumentBuilder builder = factory.newDocumentBuilder();
        Document doc = builder.parse(body);
        Node name = doc.getElementsByTagName("displayName").item(0);
        return "imported " + (name == null ? "(unnamed)" : name.getTextContent());
    }
}
