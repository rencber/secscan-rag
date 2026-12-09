package app;
import testcasesupport.*;
import javax.servlet.http.*;
public class Case37 extends AbstractTestCase
{
    public void step1() throws Throwable
    {
        int data;
        data = 100;
        int array[] = { 0, 1, 2, 3, 4 };
        if (data >= 0)
        {
            IO.writeLine(array[data]);
        }
        else
        {
            IO.writeLine("Array index out of bounds");
        }
    }
    public void step2() throws Throwable
    {
        step3();
        step4();
    }
    private void step3() throws Throwable
    {
        int data;
        data = 2;
        int array[] = { 0, 1, 2, 3, 4 };
        if (data >= 0)
        {
            IO.writeLine(array[data]);
        }
        else
        {
            IO.writeLine("Array index out of bounds");
        }
    }
    private void step4() throws Throwable
    {
        int data;
        data = 100;
        int array[] = { 0, 1, 2, 3, 4 };
        if (data >= 0 && data < array.length)
        {
            IO.writeLine(array[data]);
        }
        else
        {
            IO.writeLine("Array index out of bounds");
        }
    }
}
