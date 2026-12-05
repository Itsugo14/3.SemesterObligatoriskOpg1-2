TrophiesRepository repository = new();

while (true)
{
    Console.WriteLine("Trophies");
    Console.WriteLine("========");
    Console.WriteLine("1. List trophies");
    Console.WriteLine("2. Filter trophies by year");
    Console.WriteLine("3. Sort trophies by competition");
    Console.WriteLine("4. Sort trophies by year");
    Console.WriteLine("5. Find trophy by ID");
    Console.WriteLine("6. Add trophy");
    Console.WriteLine("7. Update trophy");
    Console.WriteLine("8. Remove trophy");
    Console.WriteLine("0. Exit");
    Console.Write("\nChoose an option: ");

    string? option = Console.ReadLine();
    if (option == null)
    {
        return;
    }

    try
    {
        switch (option)
        {
            case "1":
                PrintTrophies(repository.Get());
                break;
            case "2":
                Console.Write("Year: ");
                if (int.TryParse(Console.ReadLine(), out int filterYear))
                {
                    PrintTrophies(repository.Get(year: filterYear));
                }
                else
                {
                    Console.WriteLine("Invalid year.");
                }
                break;
            case "3":
                PrintTrophies(repository.Get(sortByCompetition: true));
                break;
            case "4":
                PrintTrophies(repository.Get(sortByYear: true));
                break;
            case "5":
                Console.Write("Trophy ID: ");
                if (int.TryParse(Console.ReadLine(), out int findId))
                {
                    Console.WriteLine(repository.GetById(findId));
                }
                else
                {
                    Console.WriteLine("Invalid ID.");
                }
                break;
            case "6":
                Trophy? newTrophy = ReadTrophy();
                if (newTrophy != null)
                {
                    newTrophy.Validate();
                    Trophy added = repository.Add(newTrophy);
                    Console.WriteLine($"Added: {added}");
                }
                break;
            case "7":
                if (TryReadId("Trophy ID to update: ", out int updateId))
                {
                    Trophy? replacement = ReadTrophy(updateId);
                    if (replacement != null)
                    {
                        replacement.Validate();
                        Trophy updated = repository.Update(updateId, replacement);
                        Console.WriteLine($"Updated: {updated}");
                    }
                }
                break;
            case "8":
                if (TryReadId("Trophy ID to remove: ", out int removeId))
                {
                    Trophy removed = repository.Remove(removeId);
                    Console.WriteLine($"Removed: {removed}");
                }
                break;
            case "0":
                return;
            default:
                Console.WriteLine("Unknown option.");
                break;
        }
    }
    catch (Exception exception) when (
        exception is ArgumentException ||
        exception is ArgumentNullException ||
        exception is KeyNotFoundException)
    {
        Console.WriteLine($"Error: {exception.Message}");
    }

    Console.WriteLine("\nPress Enter to continue...");
    Console.ReadLine();
}

static void PrintTrophies(List<Trophy> trophies)
{
    if (trophies.Count == 0)
    {
        Console.WriteLine("No trophies found.");
        return;
    }

    foreach (Trophy trophy in trophies)
    {
        Console.WriteLine(trophy);
    }
}

static bool TryReadId(string prompt, out int id)
{
    Console.Write(prompt);
    if (int.TryParse(Console.ReadLine(), out id))
    {
        return true;
    }

    Console.WriteLine("Invalid ID.");
    id = 0;
    return false;
}

static Trophy? ReadTrophy(int id = 0)
{
    Console.Write("Competition: ");
    string? competition = Console.ReadLine();

    Console.Write("Year: ");
    if (!int.TryParse(Console.ReadLine(), out int year))
    {
        Console.WriteLine("Invalid year.");
        return null;
    }

    return new Trophy(id, competition, year);
}
