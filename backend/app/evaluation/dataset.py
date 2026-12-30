EVALUATION_DATASET = [
    {
        "query": "createApplication",
        "category": "identifier",
        "expected_chunks": [
            ("lib/express.js", "createApplication")
        ]
    },
    {
        "query": "app.handle",
        "category": "identifier",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "query": "app.listen",
        "category": "identifier",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "query": "res.send",
        "category": "identifier",
        "expected_chunks": [
            ("lib/response.js", "res.send")
        ]
    },
    {
        "query": "Where is a new Express application created?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/express.js", "createApplication")
        ]
    },
    {
        "query": "Where are incoming HTTP requests handled by the application?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "query": "How does Express start listening for incoming connections?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "query": "Where is middleware registered in the application?",
        "category": "natural_language",
        "expected_chunks": [
            ("lib/application.js", "app.use")
        ]
    },
    {
        "query": "Where are application settings enabled and disabled?",
        "category": "multi_target",
        "expected_chunks": [
            ("lib/application.js", "app.enable"),
            ("lib/application.js", "app.disable")
        ]
    },
    {
        "query": "Where are application settings checked for enabled or disabled status?",
        "category": "multi_target",
        "expected_chunks": [
            ("lib/application.js", "app.enabled"),
            ("lib/application.js", "app.disabled")
        ]
    }
]


EVALUATION_DATASET.extend([
    {
        "query": "How does app.handle process incoming requests?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "query": "Where is createApplication defined in Express?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/express.js", "createApplication")
        ]
    },
    {
        "query": "How does res.send send a response to the client?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/response.js", "res.send")
        ]
    },
    {
        "query": "How does app.use register middleware?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.use")
        ]
    },
    {
        "query": "What happens internally when app.listen is called?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "query": "How does app.render render a view?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.render")
        ]
    },
    {
        "query": "Where does app.defaultConfiguration initialize settings?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.defaultConfiguration")
        ]
    },
    {
        "query": "How does app.set store application settings?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.set")
        ]
    },
    {
        "query": "How does res.redirect perform an HTTP redirect?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/response.js", "res.redirect")
        ]
    },
    {
        "query": "What does app.route do internally?",
        "category": "mixed",
        "expected_chunks": [
            ("lib/application.js", "app.route")
        ]
    }
])