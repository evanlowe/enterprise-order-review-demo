# Enterprise Order Review Demo

Small order-service repository used to demonstrate two independent pull-request review strategies.

The workflow reads the two specifications under `review-specs/`, submits one review job, waits for completion, and writes two separate comments to the pull request.

Required repository secrets:

- `PR_SERVER_URL`
- `PR_SERVER_API_KEY`

