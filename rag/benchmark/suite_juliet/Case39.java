package app;
import testcasesupport.*;
import java.security.MessageDigest;
import java.security.SecureRandom;
public class Case39 extends AbstractTestCase
{
    public void step1() throws Throwable
    {
        MessageDigest hash = MessageDigest.getInstance("SHA-512");
        byte[] hashValue = hash.digest("hash me".getBytes("UTF-8"));
        IO.writeLine(IO.toHex(hashValue));
    }
    public void step2() throws Throwable
    {
        step3();
    }
    private void step3() throws Throwable
    {
        MessageDigest hash = MessageDigest.getInstance("SHA-512");
        SecureRandom prng = SecureRandom.getInstance("SHA1PRNG");
        hash.update(prng.generateSeed(32));
        byte[] hashValue = hash.digest("hash me".getBytes("UTF-8"));
        IO.writeLine(IO.toHex(hashValue));
    }
}
