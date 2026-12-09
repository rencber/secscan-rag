package com.acme.audit;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.sql.*;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import javax.sql.DataSource;

public class AuditRepository {
    private static final Map<String, String> SORTS =
            Map.of("time", "created_at", "actor", "actor_id", "action", "action");

    private final DataSource ds;
    private final Path attachmentsRoot;

    public AuditRepository(DataSource ds, Path attachmentsRoot) {
        this.ds = ds;
        this.attachmentsRoot = attachmentsRoot.toAbsolutePath().normalize();
    }

    public List<String> search(long tenantId, String actionPrefix, String sortKey) throws SQLException {
        String column = SORTS.getOrDefault(sortKey, "created_at");
        String sql = "SELECT action FROM audit_log WHERE tenant_id = ? AND action LIKE ? ESCAPE '\\' ORDER BY " + column + " DESC LIMIT 200";
        try (Connection c = ds.getConnection(); PreparedStatement ps = c.prepareStatement(sql)) {
            ps.setLong(1, tenantId);
            ps.setString(2, actionPrefix.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%");
            List<String> out = new ArrayList<>();
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) out.add(rs.getString(1));
            }
            return out;
        }
    }

    public byte[] readAttachment(long tenantId, String name) throws IOException {
        Path base = attachmentsRoot.resolve(Long.toString(tenantId)).normalize();
        Path target = base.resolve(name).normalize();
        if (!target.startsWith(base) || target.equals(base)) {
            throw new SecurityException("invalid attachment name");
        }
        return Files.readAllBytes(target);
    }
}
