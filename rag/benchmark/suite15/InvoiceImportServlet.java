package com.acme.billing;

import java.io.IOException;
import java.io.InputStream;
import java.math.BigDecimal;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.w3c.dom.Document;
import org.w3c.dom.Element;

public class InvoiceImportServlet extends HttpServlet {
    private final InvoiceRepository repo = new InvoiceRepository();

    private Document parse(InputStream in) throws Exception {
        DocumentBuilderFactory f = DocumentBuilderFactory.newInstance();
        f.setNamespaceAware(true);
        DocumentBuilder b = f.newDocumentBuilder();
        return b.parse(in);
    }

    private static String text(Element root, String tag) {
        return root.getElementsByTagName(tag).item(0).getTextContent().trim();
    }

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp) throws IOException {
        try {
            Element root = parse(req.getInputStream()).getDocumentElement();
            String number = text(root, "number");
            String customer = text(root, "customer");
            BigDecimal amount = new BigDecimal(text(root, "amount"));
            repo.save(number, customer, amount);
            resp.setStatus(201);
            resp.setContentType("text/plain");
            resp.getWriter().write("imported invoice " + number + " for " + customer);
        } catch (Exception e) {
            resp.sendError(400, "invalid invoice");
        }
    }
}
