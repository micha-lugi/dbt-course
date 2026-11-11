Welcome to your new dbt project!

### Running the project

Use `dbt build` to run seeds, models, and tests in dependency order.

If running models and tests separately, load seed files first with `dbt seed`,
then run `dbt run` and `dbt test`. `dbt run` does not load seeds, so models
that reference a seed will fail if the seed table has not been created.


### Resources:
- Learn more about dbt [in the docs](https://docs.getdbt.com/docs/introduction)
- Check out [Discourse](https://discourse.getdbt.com/) for commonly asked questions and answers
- Join the [chat](https://community.getdbt.com/) on Slack for live discussions and support
- Find [dbt events](https://events.getdbt.com) near you
- Check out [the blog](https://blog.getdbt.com/) for the latest news on dbt's development and best practices
