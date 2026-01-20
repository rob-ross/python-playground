import numpy as np
from matplotlib import pyplot as plt
from scipy.interpolate import make_interp_spline, PchipInterpolator


def binary_search_recursive(target_int:int, ints:list[int], left:int, right:int) -> tuple[int, int]:
    operations: int = 0
    operations +=1  # assignment
    middle = int(( left + right ) / 2)
    operations += 4
    
    # print(f"{left=}, {middle=}, {right=}")
    
    if left > right:
        operations += 3  # comparison, if test, return
        return -1, operations
    
    find_index: int  = -1
    operations += 1

    if ints[middle] == target_int:
        operations += 3
        find_index = middle
        operations += 1
    elif ints[middle] < target_int:
        operations += 3    
        find_index, ops = binary_search_recursive(target_int, ints, middle + 1, right)
        operations += ops
    elif  ints[middle] > target_int:
        operations += 3        
        find_index, ops = binary_search_recursive(target_int, ints, left, middle -1)
        operations += ops
        
        operations += 1
    return find_index, operations
    

def binary_search_loop(target_int, ints) -> tuple[int, int]:
    """ Return index of target_int, or -1 if not found."""
    operations: int = 0
    left = 0
    right = len(ints) - 1
    find_index = -1
    operations += 6
    
    while left <= right:
        operations += 2  # comparison, eval in while
        middle = int( (left + right) / 2)
        operations += 3  # division, conversion to int, assignment
        
        # print(f"{left=}, {middle=}, {right=}")
        
        if ints[middle] == target_int:
            operations += 3  # lookup, comparison, if test
            find_index = middle
            operations += 1  # assignment statement
            break
        elif ints[middle] < target_int:
            operations += 3  # lookup, comparison, if test        
            left = middle + 1
            operations += 2  # addition, store
        else:
            right = middle - 1
            operations += 2  # subtraction, store
    
    operations += 1  # return statement                
    return find_index, operations


def t_1():
    start = 1
    end = 100
    ints = list(range(start, end + 1))  # 100 ints in sorted order

    
    # find operations for searches for each possible value in list
    total_operations_loop = 0
    total_operations_recursive = 0
    for target_int in ints:
        find_index, operations = binary_search_loop(target_int, ints)
        total_operations_loop += operations
        print(f"loop: target={target_int}, index={find_index} operations={operations}")
        
        find_index, operations = binary_search_recursive(target_int, ints, 0, len(ints) - 1)
        total_operations_recursive += operations
        print(f"recursive: target={target_int}, index={find_index} operations={operations}")
    
    print(f"total loop operations for {len(ints)} searches: {total_operations_loop}, average operations per search: {total_operations_loop/100}")
    print(f"total recursive operations for {len(ints)} searches: {total_operations_recursive}, average operations per search: {total_operations_recursive/100}")

def t_2() -> dict[int, tuple[int, int]]:
    # test our binary search algorithms with exponentially increasing sizes of n. Should see logarithmic scaling. 
    start = 1
    operation_counts: dict[int, tuple[int, int, int]] = {}
    for n_exp in range(1, 9): # N from 10^1 to 10^10
        end = 10 ** n_exp
        ints = list(range(start, end + 1))
        # find operations for searches for each possible value in list
        total_operations_loop = 0
        total_operations_recursive = 0
        
        # we include two target values not in list, one too small, one too large.
        num_searches = 0
        step = 1
        if n_exp > 6:
            #  we'll just test 1/10 of the values
            step = 10 ** (n_exp - 6)
            end += step + 1
        search_range = range(start - 1, end + 1 + 1, step)
            
        for target_int in search_range:
            num_searches += 1
            find_index, operations = binary_search_loop(target_int, ints)
            total_operations_loop += operations
            # print(f"loop: target={target_int}, index={find_index} operations={operations}")
            
            find_index, operations = binary_search_recursive(target_int, ints, 0, len(ints) - 1)
            total_operations_recursive += operations
            # print(f"recursive: target={target_int}, index={find_index} operations={operations}")    
        print(f"total loop operations for {num_searches} searches: {total_operations_loop}, average operations per search: {total_operations_loop/num_searches}")
        print(f"total recursive operations for {num_searches} searches: {total_operations_recursive}, average operations per search: {total_operations_recursive/num_searches}")
        #     
        operation_counts[10 ** n_exp] = num_searches, total_operations_loop, total_operations_recursive
    
    print(operation_counts)
    return { k: (v[1] // v[0], v[2] // v[0]) for k, v in operation_counts.items()}

PointList = list[tuple[float, float]]


def plot_smooth_curve(points: PointList, label: str, range_x:int, range_y:int):
    if not points:
        return
    
    x_val = [p[0] for p in points]
    y_val = [p[1] for p in points]
    
    # Convert to numpy arrays
    x_np = np.array(x_val)
    y_np = np.array(y_val)
    
    # Create smooth curve using spline interpolation
    # We need enough points for interpolation
    if len(points) > 3:

        # x_new = np.linspace(x_np.min(), range_x, 300)
        # spl = make_interp_spline(x_np, y_np, k=3)  # B-spline with degree 3
        
        x_new = np.linspace(x_np.min(), x_np.max(), 300)
        spl = PchipInterpolator(x_np, y_np)        
        
        
        y_smooth = spl(x_new)
        line, = plt.plot(x_new, y_smooth, label=label)
        
        # Add label at the end_index of the curve or where it exits the graph
        y_limit = range_y
        label_y_target = range_y - 50
        visible_x_limit = range_x
        
        if np.max(y_smooth) > y_limit:
            # If curve goes out of bounds, label it below the top edge
            idx = (np.abs(y_smooth - label_y_target)).argmin()
            # print(f"Curve {label} exceeds y limit, labeling at y={label_y_target}")
            ha = 'right'
            adjusted_y = range_y - 10            
            plt.text(x_new[idx], adjusted_y, f"  {label}",
                     color=line.get_color(),
                     verticalalignment='top',
                     horizontalalignment=ha)
        else:
            # Otherwise label it at the end_index or visible limit            
            idx = (np.abs(x_new - visible_x_limit)).argmin()
            ha = 'right'
            
            plt.text(x_new[idx], y_smooth[idx], f"  {label}",
                     color=line.get_color(),
                     verticalalignment='bottom',
                     horizontalalignment=ha)
    
    
    else:
        # not enough points, fall back to a linear plot
        line, = plt.plot(x_np, y_np, label=label)
        plt.text(x_np[-1], y_np[-1], f"  {label}",
                 color=line.get_color(),
                 verticalalignment='bottom',
                 horizontalalignment='right')

def plot_linear_functions(file_name: str = "binary_search_performance.png"):
    graph_range_x = 100000
    graph_range_y = 300
    data = t_2()
    # show_data(graph_range_x, graph_range_y)
    
    plt.figure(figsize=(12, 8)) # width, height in inches
    
    loop_data = [ (k, v[0]) for k, v in data.items()]
    recursion_data = [ (k, v[1]) for k, v in data.items()]
    
    graph_range_x = max(loop_data, key=lambda x: x[0])[0]
    print(f"{graph_range_x=}")
    
    print(f"{loop_data=}")
    print(f"{recursion_data=}")
    
    plot_smooth_curve(loop_data, "Binary Search loop", graph_range_x, graph_range_y)
    plot_smooth_curve(recursion_data, "Binary Search Recursive", graph_range_x, graph_range_y)

    
    plt.title("Big O Complexity Binary Search")
    plt.xlabel("Elements (n)")
    plt.ylabel("Operations")
    plt.legend()
    plt.grid(True)
    plt.ylim(0, graph_range_y)  # graph viewport limits
    plt.xlim(0, graph_range_x)
    
    plt.savefig(file_name)
    print(f"Graph saved to {file_name}")


def main():
    plot_linear_functions()


if __name__ == '__main__':
    main()