package app;
import testcasesupport.*;
import java.security.MessageDigest;
public class Case32 extends AbstractTestCase
{
    public void step1() throws Throwable
    {
        String input = "Test Input";
        MessageDigest messageDigest = MessageDigest.getInstance("MD5");
        byte[] hashValue = messageDigest.digest(input.getBytes("UTF-8"));
        IO.writeLine(IO.toHex(hashValue));
    }
    public void step2() throws Throwable
    {
        step3();
    }
    private void step3() throws Throwable
    {
        String input = "Test Input";
        MessageDigest messageDigest = MessageDigest.getInstance("SHA-512");
        byte[] hashValue = messageDigest.digest(input.getBytes("UTF-8"));
        IO.writeLine(IO.toHex(hashValue));
    }
}
