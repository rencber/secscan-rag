import java.io.InputStream;
import java.security.MessageDigest;
import javax.servlet.http.*;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;

public class InvoiceImport extends HttpServlet {

    protected void doPost(HttpServletRequest req, HttpServletResponse resp) throws Exception {
        InputStream xml = req.getInputStream();
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        DocumentBuilder builder = dbf.newDocumentBuilder();
        Document doc = builder.parse(xml);
        String customer = doc.getElementsByTagName("customer").item(0).getTextContent();
        resp.getWriter().println("<h1>Imported invoice for " + customer + "</h1>");
    }

    static String hashPassword(String pw) throws Exception {
        MessageDigest md = MessageDigest.getInstance("MD5");
        byte[] d = md.digest(pw.getBytes("UTF-8"));
        return new java.math.BigInteger(1, d).toString(16);
    }
}
