TRIAGE_DATASET = [
    {
        "title": "Server fails to start listening",
        "description": "Calling app.listen on an occupied port causes an error.",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "title": "Middleware registration fails",
        "description": "Calling app.use without a middleware function throws a TypeError.",
        "expected_chunks": [
            ("lib/application.js", "app.use")
        ]
    },
    {
        "title": "Response body is sent incorrectly",
        "description": "Calling res.send with a JavaScript object returns unexpected JSON.",
        "expected_chunks": [
            ("lib/response.js", "res.send"),
            ("lib/response.js", "res.json")
        ]
    },
    {
        "title": "Application settings are ignored",
        "description": "Calling app.set does not update the application configuration.",
        "expected_chunks": [
            ("lib/application.js", "app.set")
        ]
    },
    {
        "title": "View rendering fails",
        "description": "Calling app.render fails to locate the requested template.",
        "expected_chunks": [
            ("lib/application.js", "app.render")
        ]
    },
    {
        "title": "Request handling crashes",
        "description": "Incoming HTTP requests cause an exception inside app.handle.",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "title": "Middleware fails after mounting a sub-application",
        "description": "Requests to a mounted application fail to restore the original request prototype.",
        "expected_chunks": [
            ("lib/application.js", "app.use"),
            ("lib/application.js", "mounted_app")
        ]
    },
    {
        "title": "Redirect returns incorrect status code",
        "description": "Calling res.redirect returns an unexpected HTTP status code.",
        "expected_chunks": [
            ("lib/response.js", "res.redirect")
        ]
    }
]

NATURAL_TRIAGE_DATASET = [
    {
        "title": "Server crashes when starting on an occupied port",
        "description": "Starting the server on a port already in use causes an unhandled error instead of invoking the error callback.",
        "expected_chunks": [
            ("lib/application.js", "app.listen")
        ]
    },
    {
        "title": "Unable to register middleware",
        "description": "Passing an invalid middleware during registration throws a TypeError instead of being handled gracefully.",
        "expected_chunks": [
            ("lib/application.js", "app.use")
        ]
    },
    {
        "title": "Sending objects produces unexpected response",
        "description": "Returning a JavaScript object to the client results in unexpected JSON serialization.",
        "expected_chunks": [
            ("lib/response.js", "res.send"),
            ("lib/response.js", "res.json")
        ]
    },
    {
        "title": "Application configuration changes are ignored",
        "description": "Updating an application setting at runtime does not reflect the new value.",
        "expected_chunks": [
            ("lib/application.js", "app.set")
        ]
    },
    {
        "title": "Template rendering fails",
        "description": "The application fails to locate a view template despite the file existing in the configured directory.",
        "expected_chunks": [
            ("lib/application.js", "app.render")
        ]
    },
    {
        "title": "Incoming requests cause server errors",
        "description": "Every incoming HTTP request causes an exception before reaching the registered routes.",
        "expected_chunks": [
            ("lib/application.js", "app.handle")
        ]
    },
    {
        "title": "Parent application state is lost after a nested application finishes",
        "description": "After a mounted application passes control back, subsequent middleware sees incorrect request and response prototypes.",
        "expected_chunks": [
            ("lib/application.js", "app.use"),
            ("lib/application.js", "mounted_app")
        ]
    },
    {
        "title": "Redirect returns incorrect status code",
        "description": "Redirecting a client to another URL returns an unexpected HTTP status code.",
        "expected_chunks": [
            ("lib/response.js", "res.redirect")
        ]
    }
]

def prepare_triage_dataset(dataset):
    prepared_dataset = []

    for entry in dataset:
        prepared_dataset.append({
            "query": f"{entry['title']}\n{entry['description']}",
            "category": "issue_triage",
            "expected_chunks": entry["expected_chunks"]
        })

    return prepared_dataset