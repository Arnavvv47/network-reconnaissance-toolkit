def print_report(target, ip, results):

    print("\n" + "=" * 70)
    print("NETWORK RECONNAISSANCE REPORT")
    print("=" * 70)

    print(f"\nTarget : {target}")
    print(f"IP     : {ip}")

    print("\nOPEN PORTS")
    print("-" * 70)

    print(
        f"{'PORT':<10}"
        f"{'SERVICE':<15}"
        f"{'BANNER'}"
    )

    print("-" * 70)

    for result in results:

        print(
            f"{result['port']:<10}"
            f"{result['service']:<15}"
            f"{result['banner']}"
        )

    print("-" * 70)

    print(f"Total Open Ports: {len(results)}")
