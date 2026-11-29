# Claude API Tool Runner, not an agent framework

The coach runs its Claude loop with the Anthropic Python SDK's Tool Runner on its own EC2 instance, with every tool written by hand. The Claude Agent SDK was rejected because its value is built-in file, bash, and web tools the coach must not have (ADR-0003). Managed Agents was rejected because it would mount athlete files into Anthropic-hosted containers (ADR-0002). If the Tool Runner's beta interface becomes a problem, a hand-written loop over the same tools replaces it.
