from src import Extract, Load


def etl_country(country: str) -> None:
    
    extract = Extract()
    load = Load()

    print(f"Extraindo dados para: {country}...")
    universities = extract.extract_country(country)
    print(f"  {len(universities)} universidade(s) encontrada(s).")

    table_name = country.lower().replace(" ", "_")
    load.create_sqlite_table(universities, "universities", table_name)
    print(f"  Dados salvos na tabela '{table_name}' em 'universities.db'.")


if __name__ == "__main__":
    countries = ["Brazil", "France", "Germany"]

    for country in countries:
        etl_country(country)

    print("\nPipeline concluído com sucesso!")
