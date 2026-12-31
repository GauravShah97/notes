# Decorator Pattern
A **structural** pattern that adds behavior to an object by wrapping it, without changing its class.

![Coffee wrapped by a milk decorator and then a sugar decorator](../../diagrams/decorator.svg)

# Why it exists
- New behavior is added without modifying existing classes (Open/Closed).
- It avoids a subclass for every combination.

# Example: a coffee order
```java
public interface Coffee {
    String getDescription();
    double getCost();
}

public class BasicCoffee implements Coffee {
    public String getDescription() {
        return "Basic Coffee";
    }

    public double getCost() {
        return 2.00;
    }
}

public abstract class CoffeeDecorator implements Coffee {
    protected Coffee coffee;

    public CoffeeDecorator(Coffee coffee) {
        this.coffee = coffee;
    }

    public String getDescription() {
        return coffee.getDescription();
    }

    public double getCost() {
        return coffee.getCost();
    }
}

public class MilkDecorator extends CoffeeDecorator {
    public MilkDecorator(Coffee coffee) {
        super(coffee);
    }

    public String getDescription() {
        return coffee.getDescription() + ", Milk";
    }

    public double getCost() {
        return coffee.getCost() + 0.50;
    }
}

public class SugarDecorator extends CoffeeDecorator {
    public SugarDecorator(Coffee coffee) {
        super(coffee);
    }

    public String getDescription() {
        return coffee.getDescription() + ", Sugar";
    }

    public double getCost() {
        return coffee.getCost() + 0.30;
    }
}

public class Main {
    public static void main(String[] args) {
        Coffee coffee = new BasicCoffee();
        System.out.println(coffee.getDescription() + " $" + coffee.getCost());

        coffee = new MilkDecorator(coffee);
        coffee = new SugarDecorator(coffee);
        coffee = new SugarDecorator(coffee);  // Add sugar again

        System.out.println(coffee.getDescription() + " $" + coffee.getCost());
    }
}
/*
Basic Coffee $2.0
Basic Coffee, Milk, Sugar, Sugar $3.0999999999999996
*/
```

# When to use it
- Features are optional and can be combined in any order.

# When to avoid it
- There is one fixed combination, or code depends on the concrete class.

# Practical applications
- Java input and output streams, such as BufferedReader around FileReader.
- Adding logging, caching or retries around a service.

# Design points to know
- **Same interface**: a decorator can be wrapped again.
- **Money**: use BigDecimal, because double arithmetic is not exact.

> Remember: Wrap, delegate, then add.
