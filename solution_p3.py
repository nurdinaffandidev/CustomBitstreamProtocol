from solution_p2 import decode_bitstream
import concurrent.futures

def parallel_decode(bitstreams: list[str]) -> list[dict]:
    results = []

    # with concurrent.futures.ThreadPoolExecutor() as executor:
    #     results = list(executor.map(decode_bitstream, bitstreams))

    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [executor.submit(decode_bitstream, bitstream) for bitstream in bitstreams]

        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            results.append(result)

    return results


if __name__ == "__main__":
    print(f"Results = {parallel_decode(["0101001?101010", "0101001?10101?"])}")

