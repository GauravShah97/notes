# SOLID Principles
Five design principles for object-oriented programming that make software easier to maintain, extend and scale.

![The five SOLID principles](../../diagrams/solid.svg)

# Why they exist
- A change in one place should not break unrelated code.
- New behavior should be added without rewriting what works.

# The five
| Letter | Principle | In one line |
|---|---|---|
| **S** | Single Responsibility | A class should have only one reason to change. |
| **O** | Open/Closed | Open for extension, closed for modification. |
| **L** | Liskov Substitution | Subtypes must be substitutable for their base types. |
| **I** | Interface Segregation | Clients should not depend on methods they do not use. |
| **D** | Dependency Inversion | Depend on abstractions, not on concrete classes. |

# Single Responsibility
Do not mix business logic with printing or database code.

```java
// Bad example
class Invoice {
    private List<Item> items;

    public double calculateTotal() {
        return items.stream().mapToDouble(Item::getPrice).sum();
    }

    public void printInvoice() {  // Bad: printing is not invoice's job
        System.out.println("Total: " + calculateTotal());
    }
}

// Good Example

class Invoice {
    private List<Item> items;

    public Invoice(List<Item> items) {
        this.items = items;
    }

    public double calculateTotal() {
        return items.stream().mapToDouble(Item::getPrice).sum();
    }
}

class InvoicePrinter {
    public void print(Invoice invoice) {
        System.out.println("Total: " + invoice.calculateTotal());
    }
}
```

# Open/Closed
Add a new class instead of another branch.

```java
// Bad Example
class DiscountCalculator {
    public double getDiscount(String type) {
        if (type.equals("loyalty")) {
            return 10;
        } else if (type.equals("holiday")) {
            return 15;
        } // must modify this method for every new discount type
        return 0;
    }
}

// Good Example
interface Discount {
    double getDiscount();
}

class LoyaltyDiscount implements Discount {
    public double getDiscount() {
        return 10;
    }
}

class HolidayDiscount implements Discount {
    public double getDiscount() {
        return 15;
    }
}

class PriceCalculator {
    public double calculate(double price, Discount discount) {
        return price - discount.getDiscount();
    }
}
```

# Liskov Substitution
A Square that changes how a Rectangle behaves, or a penguin that cannot fly, breaks this.

```java
// Bad example: an Ostrich is a Bird, but breaks what Bird promises
class Bird {
    public void fly() {}
}

class Ostrich extends Bird {
    public void fly() {
        throw new UnsupportedOperationException("I can't fly!");
    }
}

// Good example: only birds that can fly promise to fly
class Bird {
    public void eat() {
        System.out.println("Eating");
    }
}

class FlyingBird extends Bird {
    public void fly() {
        System.out.println("Flying");
    }
}

class Sparrow extends FlyingBird {}

class Ostrich extends Bird {}
```

# Interface Segregation
Prefer small, specific interfaces.

```java
// Bad Example
interface Machine {
    void print();
    void scan();
    void fax();
}

class OldPrinter implements Machine {
    public void print() {}
    public void scan() {
        throw new UnsupportedOperationException(); // Bad
    }
    public void fax() {
        throw new UnsupportedOperationException();
    }
}

// Good Example

interface Printer {
    void print();
}

interface Scanner {
    void scan();
}

class MultiFunctionPrinter implements Printer, Scanner {
    public void print() {
        System.out.println("Printing...");
    }
    public void scan() {
        System.out.println("Scanning...");
    }
}
```

# Dependency Inversion
High-level and low-level modules both depend on an interface, so the implementation can be swapped.

```java
// Bad Example
class Service {
    private MySQLDatabase db = new MySQLDatabase();  // Tightly coupled

    public void saveData(String data) {
        db.save(data);
    }
}

// Good Example
interface Database {
    void save(String data);
}

class MySQLDatabase implements Database {
    public void save(String data) {
        System.out.println("Saving to MySQL");
    }
}

class Service {
    private Database db;

    public Service(Database db) {
        this.db = db;
    }

    public void saveData(String data) {
        db.save(data);
    }
}
```

> Remember: These are guides, not laws. Apply them where change is likely.
