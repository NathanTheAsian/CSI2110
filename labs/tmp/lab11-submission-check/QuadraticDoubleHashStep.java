// ==========================================================================
// CSI2110 Lab code: Hash Tables
// ==========================================================================
// (C)opyright:
//
//   Lachlan Plant
//   SITE, University of Ottawa
//   800 King Edward Ave.
//   Ottawa, On., K1N 6N5
//   Canada. 
//   http://www.site.uottawa.ca
// 
// Creator: lplant (Lachlan Plant)
// Email:   lplan053@uottawa.ca
// ==========================================================================
public class QuadraticDoubleHashStep implements SteppingFunction{
        public long step(int i, long data, int size){
        long stride = size <= 1 ? 1 : 1 + Math.floorMod(data, (long)size - 1);
        return ((long)i * i % size) * stride;
    }
    public String getType(){return "Quadratic Double Hashing";}
}
