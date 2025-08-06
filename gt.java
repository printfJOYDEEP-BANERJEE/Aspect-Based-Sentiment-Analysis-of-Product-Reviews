import java.util.*;
class evenodd{
    public static void input(int a){
        int x=a;
        if(x%2==0)
            System.out.println(x+" is EVEN number.");
        else
            System.out.print(x+" is ODD number.");
    }

}
public class gt{
    public static void main(String[] args){
        System.out.println("Enter a number:-");
        Scanner sc=new Scanner(System.in);
        int val=sc.nextInt();
        gt k=new gt();
        evenodd.input(val);

    }
}