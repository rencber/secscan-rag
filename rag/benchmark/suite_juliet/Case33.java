package app;
import testcasesupport.*;
import java.security.SecureRandom;
import java.util.Random;
public class Case33 extends AbstractTestCase
{
    public void step1() throws Throwable
    {
        Random random = new Random();
        IO.writeLine("" + random.nextInt());
    }
    public void step2() throws Throwable
    {
        step3();
    }
    private void step3() throws Throwable
    {
        SecureRandom secureRandom = new SecureRandom();
        IO.writeLine("" + secureRandom.nextDouble());
    }
}
