package com.example.directory;

import javax.naming.NamingEnumeration;
import javax.naming.directory.DirContext;
import javax.naming.directory.SearchControls;
import javax.naming.directory.SearchResult;
import javax.servlet.http.HttpServletRequest;
import javax.xml.xpath.XPath;
import javax.xml.xpath.XPathFactory;
import org.w3c.dom.Document;

public class DirectoryService {
    private final DirContext ctx;
    private final Document permissions;

    public DirectoryService(DirContext ctx, Document permissions) {
        this.ctx = ctx;
        this.permissions = permissions;
    }

    public NamingEnumeration<SearchResult> findUser(HttpServletRequest req) throws Exception {
        String uid = req.getParameter("uid");
        String filter = String.format("(&(objectClass=person)(uid=%s))", uid);
        SearchControls sc = new SearchControls();
        sc.setSearchScope(SearchControls.SUBTREE_SCOPE);
        return ctx.search("ou=people,dc=example,dc=org", filter, sc);
    }

    public boolean canAccess(HttpServletRequest req) throws Exception {
        String role = req.getHeader("X-Role");
        String resource = req.getParameter("resource");
        XPath xp = XPathFactory.newInstance().newXPath();
        StringBuilder q = new StringBuilder("count(/acl/rule[@role='");
        q.append(role).append("' and @resource='").append(resource).append("'])");
        Double n = (Double) xp.evaluate(q.toString(), permissions, javax.xml.xpath.XPathConstants.NUMBER);
        return n > 0;
    }
}
