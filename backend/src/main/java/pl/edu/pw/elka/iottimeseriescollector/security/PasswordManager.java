package pl.edu.pw.elka.iottimeseriescollector.security;

import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

@Component
public class PasswordManager {

    private final PasswordEncoder passwordEncoder;

    public PasswordManager() {
        this.passwordEncoder = new BCryptPasswordEncoder(12);
    }

    public boolean verifyPassword(String rawPassword, String savedHash) {
        if (rawPassword == null || savedHash == null) {
            return false;
        }
        return passwordEncoder.matches(rawPassword, savedHash);
    }

    public String hashPassword(String password) {
        return passwordEncoder.encode(password);
    }
}
