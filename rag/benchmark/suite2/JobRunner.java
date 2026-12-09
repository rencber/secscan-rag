import java.io.ObjectInputStream;
import java.net.ServerSocket;
import java.net.Socket;

public class JobRunner {

    public static void main(String[] args) throws Exception {
        ServerSocket server = new ServerSocket(7000);
        while (true) {
            Socket s = server.accept();
            ObjectInputStream in = new ObjectInputStream(s.getInputStream());
            Job job = (Job) in.readObject();
            run(job);
            s.close();
        }
    }

    static void run(Job job) throws Exception {
        Process p = Runtime.getRuntime().exec("backup.sh " + job.target);
        p.waitFor();
    }
}

class Job implements java.io.Serializable {
    String target;
}
