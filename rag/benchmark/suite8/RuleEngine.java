package com.acme.pricing;

import javax.script.ScriptEngine;
import javax.script.ScriptEngineManager;
import javax.script.ScriptException;
import javax.servlet.http.HttpServletRequest;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

public class RuleEngine {
    private final ScriptEngine engine = new ScriptEngineManager().getEngineByName("javascript");
    private final Map<String, String> rules = new ConcurrentHashMap<>();

    public void register(HttpServletRequest req) {
        String sku = req.getParameter("sku");
        String formula = req.getParameter("formula");
        rules.put(sku, formula);
    }

    private String formulaFor(String sku) {
        return rules.getOrDefault(sku, "price");
    }

    public double quote(String sku, double price) throws ScriptException {
        engine.put("price", price);
        Object result = engine.eval(formulaFor(sku));
        return ((Number) result).doubleValue();
    }

    public int archive(HttpServletRequest req) throws Exception {
        String sku = req.getParameter("sku");
        String[] cmd = {"sh", "-c", "gzip -k /var/rules/" + sku + ".rule"};
        Process p = Runtime.getRuntime().exec(cmd);
        return p.waitFor();
    }
}
