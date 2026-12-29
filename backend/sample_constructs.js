function add(a, b) {
    return a + b;
}

const subtract = function(a, b) {
    return a - b;
};

const multiply = (a, b) => {
    return a * b;
};

app.handle = function handle(req, res) {
    res.send("Hello");
};

app.listen = (port) => {
    console.log(port);
};

const user = {
    login: function() {
        return true;
    },

    logout() {
        return false;
    }
};

class UserService {
    constructor(name) {
        this.name = name;
    }

    getName() {
        return this.name;
    }

    async fetchUser() {
        return this.name;
    }
}

module.exports = function createApp() {
    return {};
};

export function greet() {
    return "Hello";
}

setTimeout(function callback() {
    console.log("Done");
}, 1000);

app.get("/", (req, res) => {
    res.send("Home");
});