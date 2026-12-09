package app;
import testcasesupport.*;
import javax.servlet.http.*;
public class Case38 extends AbstractTestCase
{
    public void step1() throws Throwable
    {
        short data;
        data = Short.MAX_VALUE;
        if(data > 0)
        {
            short result = (short)(data * 2);
            IO.writeLine("result: " + result);
        }
    }
    public void step2() throws Throwable
    {
        step3();
        step4();
    }
    private void step3() throws Throwable
    {
        short data;
        data = 2;
        if(data > 0)
        {
            short result = (short)(data * 2);
            IO.writeLine("result: " + result);
        }
    }
    private void step4() throws Throwable
    {
        short data;
        data = Short.MAX_VALUE;
        if(data > 0)
        {
            if (data < (Short.MAX_VALUE/2))
            {
                short result = (short)(data * 2);
                IO.writeLine("result: " + result);
            }
            else
            {
                IO.writeLine("data value is too large to perform multiplication.");
            }
        }
    }
}
