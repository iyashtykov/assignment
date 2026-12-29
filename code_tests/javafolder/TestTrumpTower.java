import org.junit.Test;

import static org.junit.Assert.assertEquals;

public class TestTrumpTower {

    @Test
    public void topFloorIs68() {
        TrumpTower tower = new TrumpTower();
        assertEquals("The tower must sound HIGHER!", 68, tower.topFloorName(58));
    }

}
