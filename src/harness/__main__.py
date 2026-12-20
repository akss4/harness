from harness.config.settings import load_settings


def main() -> None:
    settings = load_settings()
    settings.validate()

    print(f"Provider: {settings.provider}")
    print(f"Model: {settings.model}")



if __name__ == "__main__": #ensures main() runs when this file is executed directly as a module, rather than when imported.
    main()
