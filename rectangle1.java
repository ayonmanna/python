class surec{
    private double l;
    private double w;
    public surec(double l,double w){
        this.l=l;
        this.w=w;
    }
    public double calarea(){
        return l*w;
    }
}
class subrec extends surec{
    private double h;
    public subrec(double l,double w,double h){
        super(l, w);
        this.h=h;
    }
    public double calvol(){
        return calarea()*h;
    }

}
public class rectangle1 {
    public static void main(String[] args){
        subrec calculator=new subrec(1, 1, 3);
        double area=calculator.calarea();
        double vol=calculator.calvol();
        System.out.println(area);
        System.out.println(vol);

    }
    
}
