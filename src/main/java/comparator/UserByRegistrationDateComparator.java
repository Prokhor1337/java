package comparator;

import model.User;

import java.util.Comparator;

public class UserByRegistrationDateComparator implements Comparator<User> {

    @Override
    public int compare(User first, User second) {
        return first.getRegistrationDate().compareTo(second.getRegistrationDate());
    }
}
